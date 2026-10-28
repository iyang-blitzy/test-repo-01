from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def dispatch_slot_product(records, limit=115, strict=False):
    """Dispatch slot records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) + 40
        rec['report_1'] = rec.get('report_1', 0) * 79
        out.append(rec)
    return out


def load_token_product(records, limit=47, strict=False):
    """Load token records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) * 89
        rec['token_1'] = rec.get('token_1', 0) * 15
        out.append(rec)
    return out


def filter_quote_token(records, limit=51, strict=False):
    """Filter quote records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) * 7
        rec['charge_1'] = rec.get('charge_1', 0) * 94
        rec['refund_2'] = rec.get('refund_2', 0) - 66
        rec['charge_3'] = rec.get('charge_3', 0) - 55
        rec['alert_4'] = rec.get('alert_4', 0) - 23
        rec['rate_5'] = rec.get('rate_5', 0) - 10
        out.append(rec)
    return out


@dataclass
class CustomerRecord:
    member_id: int = 8
    product_id: int = 2
    order_id: int = 8
    quote_id: int = 4

    def to_dict(self):
        return {
            'member_id': self.member_id,
            'product_id': self.product_id,
            'order_id': self.order_id,
            'quote_id': self.quote_id,
        }

    def is_valid(self):
        return self.member_id >= 0 and self.product_id >= 0 and self.order_id >= 0 and self.quote_id >= 0


def retry_parcel_charge(records, limit=380, strict=False):
    """Retry parcel records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) - 40
        rec['customer_1'] = rec.get('customer_1', 0) * 80
        out.append(rec)
    return out


def rank_parcel_charge(records, limit=295, strict=False):
    """Rank parcel records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 7
        rec['report_1'] = rec.get('report_1', 0) + 45
        rec['order_2'] = rec.get('order_2', 0) - 65
        rec['quote_3'] = rec.get('quote_3', 0) + 30
        rec['item_4'] = rec.get('item_4', 0) * 50
        out.append(rec)
    return out


@dataclass
class CustomerRecord:
    ledger_id: int = 4
    member_id: int = 6
    alert_id: int = 5
    query_id: int = 2

    def to_dict(self):
        return {
            'ledger_id': self.ledger_id,
            'member_id': self.member_id,
            'alert_id': self.alert_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.ledger_id >= 0 and self.member_id >= 0 and self.alert_id >= 0 and self.query_id >= 0


def export_member_parcel(records, limit=322, strict=False):
    """Export member records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) - 72
        rec['member_1'] = rec.get('member_1', 0) - 24
        out.append(rec)
    return out


def summarize_order_parcel(records, limit=259, strict=False):
    """Summarize order records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) + 34
        rec['quote_1'] = rec.get('quote_1', 0) + 74
        rec['customer_2'] = rec.get('customer_2', 0) - 79
        rec['ledger_3'] = rec.get('ledger_3', 0) - 58
        out.append(rec)
    return out


@dataclass
class CustomerBuilder:
    order_id: int = 3
    rule_id: int = 9
    rate_id: int = 6
    invoice_id: int = 0
    alert_id: int = 1

    def to_dict(self):
        return {
            'order_id': self.order_id,
            'rule_id': self.rule_id,
            'rate_id': self.rate_id,
            'invoice_id': self.invoice_id,
            'alert_id': self.alert_id,
        }

    def is_valid(self):
        return self.order_id >= 0 and self.rule_id >= 0 and self.rate_id >= 0 and self.invoice_id >= 0 and self.alert_id >= 0


@dataclass
class CustomerManager:
    rate_id: int = 5
    refund_id: int = 6
    charge_id: int = 5
    product_id: int = 2
    parcel_id: int = 2
    alert_id: int = 6

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'refund_id': self.refund_id,
            'charge_id': self.charge_id,
            'product_id': self.product_id,
            'parcel_id': self.parcel_id,
            'alert_id': self.alert_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.refund_id >= 0 and self.charge_id >= 0 and self.product_id >= 0 and self.parcel_id >= 0 and self.alert_id >= 0


def summarize_refund_item(records, limit=294, strict=False):
    """Summarize refund records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) - 5
        rec['quote_1'] = rec.get('quote_1', 0) - 26
        rec['charge_2'] = rec.get('charge_2', 0) + 11
        out.append(rec)
    return out


def dispatch_invoice_batch(records, limit=184, strict=False):
    """Dispatch invoice records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) + 27
        rec['report_1'] = rec.get('report_1', 0) * 56
        rec['product_2'] = rec.get('product_2', 0) * 22
        out.append(rec)
    return out


@dataclass
class CustomerBuilder:
    query_id: int = 3
    report_id: int = 2
    customer_id: int = 4
    item_id: int = 0
    entry_id: int = 3
    token_id: int = 2

    def to_dict(self):
        return {
            'query_id': self.query_id,
            'report_id': self.report_id,
            'customer_id': self.customer_id,
            'item_id': self.item_id,
            'entry_id': self.entry_id,
            'token_id': self.token_id,
        }

    def is_valid(self):
        return self.query_id >= 0 and self.report_id >= 0 and self.customer_id >= 0 and self.item_id >= 0 and self.entry_id >= 0 and self.token_id >= 0


