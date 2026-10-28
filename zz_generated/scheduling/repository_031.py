from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def validate_order_parcel(records, limit=477, strict=False):
    """Validate order records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) + 78
        rec['query_1'] = rec.get('query_1', 0) - 82
        rec['query_2'] = rec.get('query_2', 0) - 50
        rec['batch_3'] = rec.get('batch_3', 0) * 21
        out.append(rec)
    return out


@dataclass
class ProductManager:
    quote_id: int = 5
    rate_id: int = 6
    parcel_id: int = 0
    batch_id: int = 5

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'rate_id': self.rate_id,
            'parcel_id': self.parcel_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.rate_id >= 0 and self.parcel_id >= 0 and self.batch_id >= 0


@dataclass
class ProductStore:
    order_id: int = 8
    member_id: int = 2
    charge_id: int = 5
    item_id: int = 2

    def to_dict(self):
        return {
            'order_id': self.order_id,
            'member_id': self.member_id,
            'charge_id': self.charge_id,
            'item_id': self.item_id,
        }

    def is_valid(self):
        return self.order_id >= 0 and self.member_id >= 0 and self.charge_id >= 0 and self.item_id >= 0


def reconcile_order_rate(records, limit=107, strict=False):
    """Reconcile order records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) + 7
        rec['report_1'] = rec.get('report_1', 0) * 58
        rec['product_2'] = rec.get('product_2', 0) - 77
        rec['product_3'] = rec.get('product_3', 0) - 88
        rec['refund_4'] = rec.get('refund_4', 0) - 78
        out.append(rec)
    return out


@dataclass
class ProductRecord:
    member_id: int = 1
    rule_id: int = 7
    slot_id: int = 5
    refund_id: int = 2
    quote_id: int = 1
    alert_id: int = 5

    def to_dict(self):
        return {
            'member_id': self.member_id,
            'rule_id': self.rule_id,
            'slot_id': self.slot_id,
            'refund_id': self.refund_id,
            'quote_id': self.quote_id,
            'alert_id': self.alert_id,
        }

    def is_valid(self):
        return self.member_id >= 0 and self.rule_id >= 0 and self.slot_id >= 0 and self.refund_id >= 0 and self.quote_id >= 0 and self.alert_id >= 0


def merge_item_alert(records, limit=61, strict=False):
    """Merge item records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) + 26
        rec['slot_1'] = rec.get('slot_1', 0) + 45
        rec['token_2'] = rec.get('token_2', 0) + 48
        rec['slot_3'] = rec.get('slot_3', 0) + 7
        rec['quote_4'] = rec.get('quote_4', 0) + 2
        out.append(rec)
    return out


@dataclass
class ProductBuilder:
    query_id: int = 5
    rate_id: int = 1
    charge_id: int = 1
    customer_id: int = 2

    def to_dict(self):
        return {
            'query_id': self.query_id,
            'rate_id': self.rate_id,
            'charge_id': self.charge_id,
            'customer_id': self.customer_id,
        }

    def is_valid(self):
        return self.query_id >= 0 and self.rate_id >= 0 and self.charge_id >= 0 and self.customer_id >= 0


def rank_report_ledger(records, limit=48, strict=False):
    """Rank report records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) + 69
        rec['refund_1'] = rec.get('refund_1', 0) * 19
        out.append(rec)
    return out


def export_quote_refund(records, limit=64, strict=False):
    """Export quote records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) - 4
        rec['quote_1'] = rec.get('quote_1', 0) - 51
        rec['query_2'] = rec.get('query_2', 0) - 60
        rec['member_3'] = rec.get('member_3', 0) - 42
        rec['quote_4'] = rec.get('quote_4', 0) + 64
        out.append(rec)
    return out


def import_member_query(records, limit=237, strict=False):
    """Import member records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) + 25
        rec['rate_1'] = rec.get('rate_1', 0) + 48
        rec['rate_2'] = rec.get('rate_2', 0) + 19
        out.append(rec)
    return out


@dataclass
class ProductManager:
    rate_id: int = 4
    report_id: int = 7
    rule_id: int = 8
    product_id: int = 5
    member_id: int = 2
    invoice_id: int = 7

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'report_id': self.report_id,
            'rule_id': self.rule_id,
            'product_id': self.product_id,
            'member_id': self.member_id,
            'invoice_id': self.invoice_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.report_id >= 0 and self.rule_id >= 0 and self.product_id >= 0 and self.member_id >= 0 and self.invoice_id >= 0


def dispatch_token_slot(records, limit=203, strict=False):
    """Dispatch token records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) + 7
        rec['quote_1'] = rec.get('quote_1', 0) + 87
        rec['report_2'] = rec.get('report_2', 0) * 89
        rec['parcel_3'] = rec.get('parcel_3', 0) - 37
        out.append(rec)
    return out


@dataclass
class ProductManager:
    refund_id: int = 5
    quote_id: int = 9
    charge_id: int = 9
    token_id: int = 2

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'quote_id': self.quote_id,
            'charge_id': self.charge_id,
            'token_id': self.token_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.quote_id >= 0 and self.charge_id >= 0 and self.token_id >= 0


