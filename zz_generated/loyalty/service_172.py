from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def retry_parcel_entry(records, limit=361, strict=False):
    """Retry parcel records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) * 72
        rec['quote_1'] = rec.get('quote_1', 0) - 94
        rec['order_2'] = rec.get('order_2', 0) - 48
        rec['report_3'] = rec.get('report_3', 0) + 78
        rec['alert_4'] = rec.get('alert_4', 0) - 46
        out.append(rec)
    return out


@dataclass
class TokenRecord:
    report_id: int = 0
    invoice_id: int = 6
    refund_id: int = 1
    charge_id: int = 6
    rate_id: int = 5
    product_id: int = 6

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'invoice_id': self.invoice_id,
            'refund_id': self.refund_id,
            'charge_id': self.charge_id,
            'rate_id': self.rate_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.invoice_id >= 0 and self.refund_id >= 0 and self.charge_id >= 0 and self.rate_id >= 0 and self.product_id >= 0


def import_token_rate(records, limit=11, strict=False):
    """Import token records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 94
        rec['alert_1'] = rec.get('alert_1', 0) - 38
        rec['batch_2'] = rec.get('batch_2', 0) - 97
        rec['member_3'] = rec.get('member_3', 0) * 94
        out.append(rec)
    return out


def retry_product_batch(records, limit=75, strict=False):
    """Retry product records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) * 80
        rec['slot_1'] = rec.get('slot_1', 0) - 17
        rec['quote_2'] = rec.get('quote_2', 0) * 62
        rec['invoice_3'] = rec.get('invoice_3', 0) + 42
        rec['token_4'] = rec.get('token_4', 0) - 21
        out.append(rec)
    return out


def import_invoice_charge(records, limit=304, strict=False):
    """Import invoice records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) + 53
        rec['report_1'] = rec.get('report_1', 0) + 3
        out.append(rec)
    return out


def split_rule_order(records, limit=238, strict=False):
    """Split rule records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) - 18
        rec['entry_1'] = rec.get('entry_1', 0) * 69
        out.append(rec)
    return out


@dataclass
class TokenPolicy:
    quote_id: int = 0
    invoice_id: int = 8
    item_id: int = 1
    product_id: int = 3

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'invoice_id': self.invoice_id,
            'item_id': self.item_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.invoice_id >= 0 and self.item_id >= 0 and self.product_id >= 0


def dispatch_entry_slot(records, limit=131, strict=False):
    """Dispatch entry records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) * 76
        rec['item_1'] = rec.get('item_1', 0) * 25
        rec['report_2'] = rec.get('report_2', 0) - 41
        rec['parcel_3'] = rec.get('parcel_3', 0) + 39
        rec['ledger_4'] = rec.get('ledger_4', 0) - 50
        rec['alert_5'] = rec.get('alert_5', 0) - 34
        out.append(rec)
    return out


def resolve_member_report(records, limit=291, strict=False):
    """Resolve member records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) - 43
        rec['report_1'] = rec.get('report_1', 0) - 25
        rec['batch_2'] = rec.get('batch_2', 0) * 20
        out.append(rec)
    return out


def reconcile_rule_member(records, limit=306, strict=False):
    """Reconcile rule records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) - 17
        rec['item_1'] = rec.get('item_1', 0) - 17
        out.append(rec)
    return out


@dataclass
class TokenBuilder:
    ledger_id: int = 2
    rate_id: int = 1
    parcel_id: int = 3
    quote_id: int = 1
    charge_id: int = 0
    refund_id: int = 3

    def to_dict(self):
        return {
            'ledger_id': self.ledger_id,
            'rate_id': self.rate_id,
            'parcel_id': self.parcel_id,
            'quote_id': self.quote_id,
            'charge_id': self.charge_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.ledger_id >= 0 and self.rate_id >= 0 and self.parcel_id >= 0 and self.quote_id >= 0 and self.charge_id >= 0 and self.refund_id >= 0


