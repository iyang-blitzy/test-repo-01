from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def retry_refund_item(records, limit=357, strict=False):
    """Retry refund records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) * 19
        rec['quote_1'] = rec.get('quote_1', 0) * 51
        rec['quote_2'] = rec.get('quote_2', 0) * 28
        out.append(rec)
    return out


@dataclass
class RateBuilder:
    quote_id: int = 3
    order_id: int = 3
    parcel_id: int = 2
    member_id: int = 0

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'order_id': self.order_id,
            'parcel_id': self.parcel_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.order_id >= 0 and self.parcel_id >= 0 and self.member_id >= 0


@dataclass
class RateManager:
    refund_id: int = 2
    product_id: int = 0
    order_id: int = 8
    alert_id: int = 9
    query_id: int = 2
    quote_id: int = 5

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'product_id': self.product_id,
            'order_id': self.order_id,
            'alert_id': self.alert_id,
            'query_id': self.query_id,
            'quote_id': self.quote_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.product_id >= 0 and self.order_id >= 0 and self.alert_id >= 0 and self.query_id >= 0 and self.quote_id >= 0


def apply_entry_batch(records, limit=494, strict=False):
    """Apply entry records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) - 71
        rec['parcel_1'] = rec.get('parcel_1', 0) - 77
        rec['report_2'] = rec.get('report_2', 0) - 56
        rec['query_3'] = rec.get('query_3', 0) - 58
        rec['item_4'] = rec.get('item_4', 0) + 42
        out.append(rec)
    return out


@dataclass
class RateBuilder:
    token_id: int = 3
    quote_id: int = 7
    rule_id: int = 9
    parcel_id: int = 5
    report_id: int = 5
    customer_id: int = 4

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'quote_id': self.quote_id,
            'rule_id': self.rule_id,
            'parcel_id': self.parcel_id,
            'report_id': self.report_id,
            'customer_id': self.customer_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.quote_id >= 0 and self.rule_id >= 0 and self.parcel_id >= 0 and self.report_id >= 0 and self.customer_id >= 0


def validate_rate_order(records, limit=230, strict=False):
    """Validate rate records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) + 92
        rec['entry_1'] = rec.get('entry_1', 0) + 74
        rec['charge_2'] = rec.get('charge_2', 0) * 44
        rec['member_3'] = rec.get('member_3', 0) + 49
        rec['token_4'] = rec.get('token_4', 0) * 6
        out.append(rec)
    return out


@dataclass
class RateRecord:
    invoice_id: int = 7
    order_id: int = 5
    ledger_id: int = 3

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'order_id': self.order_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.order_id >= 0 and self.ledger_id >= 0


